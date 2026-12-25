"""Sums on Grant's two pictures of a proton: charges, two-photon widths, magnets, the passes of a fold, what a life asks for, and which third is which.
No net and no simulation: lists, exact fractions and arithmetic on measured figures.  Prints and writes sums.json"""
import cmath, itertools, json, math
from fractions import Fraction as F
import numpy as np

out = {}

# ------------------------------------------------------------------ Q779: whole charges with half a unit of spin each
print("Q779. Loops with a charge of +1 or -1 and half a unit of spin each")
out["whole charges"] = {}
for n in range(1, 8):
    sums = sorted({sum(c) for c in itertools.product((1, -1), repeat=n)})
    spins = sorted({F(n, 2) - k for k in range(n // 2 + 1)})
    out["whole charges"][n] = dict(sums=sums, half_a_unit=bool(F(1, 2) in spins), nought=0 in sums)
    print("  %d loops: charges %s; can have spin 1/2: %s; can have charge 0: %s" % (n, sums, F(1, 2) in spins, 0 in sums))
out["ever both"] = any(v["half_a_unit"] and v["nought"] for v in out["whole charges"].values())
print("  a number of loops that can have spin 1/2 and charge 0:", out["ever both"])

# ------------------------------------------------------------------ Q780: whole charges that change places (Han and Nambu)
places = {"up": (1, 1, 0), "down": (0, 0, -1), "strange": (0, 0, -1)}
thirds = {"up": F(2, 3), "down": F(-1, 3), "strange": F(-1, 3)}
print("Q780. averages over three places:", {k: str(F(sum(v), 3)) for k, v in places.items()})
assert all(F(sum(v), 3) == thirds[k] for k, v in places.items())
assert [2 * sum(places["up"]) + sum(places["down"]), sum(places["up"]) + 2 * sum(places["down"])] == [3, 0]      # three places each: a proton 3/3, a neutron 0
square = {name: {q: (sum(c * c for c in places[q]) if name == "whole" else 3 * thirds[q] ** 2) for q in places} for name in ("thirds", "whole")}
PION, ETA, PRIME = 134.9768, 547.862, 957.78                 # MeV
WIDTH, MEASURED = 7.80e-3, dict(eta=1.31 * 0.3936, prime=188 * 0.02307)      # keV: the neutral pion's width sets the scale. Measured: total width times the share of two photons
angle = math.radians(-20)
out["widths"] = {}
for name, q in square.items():
    three = float(q["up"] - q["down"])                      # the pion's own mixture; 1 for both
    eight = float(q["up"] + q["down"] - 2 * q["strange"]) / math.sqrt(3)
    one = float(q["up"] + q["down"] + q["strange"]) * math.sqrt(2 / 3)
    eta = (eight * math.cos(angle) - one * math.sin(angle)) / three
    prime = (eight * math.sin(angle) + one * math.cos(angle)) / three
    out["widths"][name] = dict(pion=three, eight=eight, one=one, eta=WIDTH * (ETA / PION) ** 3 * eta ** 2, prime=WIDTH * (PRIME / PION) ** 3 * prime ** 2)
out["widths"]["measured"] = MEASURED
for name, v in out["widths"].items():
    print("  %-9s eta-prime %6.2f keV, eta %5.3f keV" % (name, v["prime"], v["eta"]))
out["how far out"] = {n: {k: out["widths"][n][k] / MEASURED[k] for k in MEASURED} for n in ("thirds", "whole")}
print("  against measured:", {n: {k: round(x, 2) for k, x in v.items()} for n, v in out["how far out"].items()})
spread = []
for degrees in range(-24, -9):                                # the mixing angle is argued over: how much hangs on it?
    a = math.radians(degrees)
    row = []
    for name in ("thirds", "whole"):
        v = out["widths"][name]
        row += [WIDTH * (PRIME / PION) ** 3 * (v["eight"] * math.sin(a) + v["one"] * math.cos(a)) ** 2 / MEASURED["prime"], WIDTH * (ETA / PION) ** 3 * (v["eight"] * math.cos(a) - v["one"] * math.sin(a)) ** 2 / MEASURED["eta"]]
    spread.append([degrees] + row)
out["mixing angle"] = spread
print("  for mixing angles from -24 to -10 degrees: eta-prime with thirds x %.2f to %.2f, with whole charges x %.2f to %.2f" % (min(r[1] for r in spread), max(r[1] for r in spread), min(r[3] for r in spread), max(r[3] for r in spread)))
print("  eta with thirds x %.2f to %.2f, with whole charges x %.2f to %.2f" % (min(r[2] for r in spread), max(r[2] for r in spread), min(r[4] for r in spread), max(r[4] for r in spread)))
scale = [min(max(abs(math.log(s * r[k] )) for k in (3, 4)) for s in np.exp(np.linspace(-3, 1, 4001))) for r in spread]
out["whole charges with a free scale, best worst miss"] = math.exp(min(scale))
print("  if whole charges may have one free scale for both: best worst miss a factor %.2f" % math.exp(min(scale)))

# ------------------------------------------------------------------ Q783: magnets
half = np.array([[0, 1], [0, 0]])                             # raises a spin
up3 = [np.kron(np.kron(*(half if j == i else np.eye(2) for j in (0, 1))), half if i == 2 else np.eye(2)) for i in range(3)]
z3 = [np.kron(np.kron(*(np.diag([0.5, -0.5]) if j == i else np.eye(2) for j in (0, 1))), np.diag([0.5, -0.5]) if i == 2 else np.eye(2)) for i in range(3)]
state = np.zeros(8)                                           # two alike ones, 0 and 1, with their spins side by side, and the third: spin 1/2 up in all
state[0b001], state[0b010], state[0b100] = 2, -1, -1          # places: loops 0, 1, 2; 1 stands for down
state /= np.linalg.norm(state)
raised, total = sum(up3) @ state, sum(z3) @ state
assert np.allclose(raised, 0) and np.allclose(total, state / 2)
magnet = lambda q: float(sum(2 * c * (state @ z @ state) for c, z in zip(q, z3)))
PROTON, NEUTRON, WEIGHT = 2.7928473446, -1.9130428, 938.27209
ratio = magnet((-1 / 3, -1 / 3, 2 / 3)) / magnet((2 / 3, 2 / 3, -1 / 3))
out["magnets"] = dict(ratio=ratio, measured=NEUTRON / PROTON, third=WEIGHT * magnet((2 / 3, 2 / 3, -1 / 3)) / PROTON, whole=WEIGHT * magnet((1, 1, -1)) / PROTON, plane=abs(sum(cmath.exp(2j * math.pi * k / 3) for k in range(3))))
out["magnets"]["three together"] = 3 * out["magnets"]["whole"] / WEIGHT
print("Q783. magnets: three at 120 degrees in a plane add to %.0e; neutron over proton %.4f, measured %.4f; weight of a part %.0f MeV with thirds, %.0f with whole charges, three of them %.2f protons" % (
    out["magnets"]["plane"], ratio, out["magnets"]["measured"], out["magnets"]["third"], out["magnets"]["whole"], out["magnets"]["three together"]))

# ------------------------------------------------------------------ Q786: the passes of a fold
print("Q786. A line laid in three: each pass is a third of its length further on")
out["passes"] = {n: (360 * n // 3) % 360 for n in range(0, 7)}
print("  waves along the whole line -> step from pass to pass, in degrees:", out["passes"])
half_unit = {n: (360 * (2 * n + 1) // 6 + 180) % 360 for n in range(0, 6)}          # n + 1/2 waves; and each full turn of the frame counts minus once
out["passes with half a unit"] = half_unit
print("  the same with half a unit of spin, frame turning along:", half_unit)
out["fold with charges"] = {}
for added in range(4):
    passes = [F(-1, 3) + (1 if k < added else 0) for k in range(3)]
    spins = "whole" if (1 + added) % 2 == 0 else "half"
    out["fold with charges"][added] = dict(sum=int(sum(passes)), passes=[str(p) for p in passes], spin=spins)
    print("  %d whole positive charges added: sum %2d, passes %s, spin a %s number" % (added, sum(passes), [str(p) for p in passes], "whole" if spins == "whole" else "half-odd"))

# ------------------------------------------------------------------ Q787: what a life asks for
PLANCK, YEAR, HBARC = 4.135667696e-21, 3.15576e7, 197.3269804            # MeV s; s; MeV fm
beat, radius = WEIGHT / PLANCK, 0.8409
asked = {life: math.log(beat * life * YEAR) for life in (2.4e34, 4.1e34)}
give = 2 * WEIGHT / HBARC * radius
out["shut"] = dict(beats=beat, asked=asked[2.4e34], asked_light=asked[4.1e34], per_radius=give, diameter=2 * give, needed=asked[2.4e34] / give)
print("Q787. a proton beats %.3g times a second; a life of 2.4e34 years asks for e^%.1f; a barrier of its own weight gives e^(%.2f d/R), so %.1f for a diameter; it would have to be %.0f radii wide" % (
    beat, asked[2.4e34], give, 2 * give, asked[2.4e34] / give))
out["cut at one voxel"] = {}
for grain in (5e-28, 3.5e-29):
    share = (grain / (radius * 1e-15)) ** 4
    out["cut at one voxel"][str(grain)] = 1 / (beat * share) / YEAR
    print("  cut at a voxel of %g m, each try let down by (d/R)^4: %.1e years" % (grain, out["cut at one voxel"][str(grain)]))
out["voxel for the life"] = radius * 1e-15 * math.exp(-asked[2.4e34] / 4)
print("  a voxel small enough for the life: %.1e m" % out["voxel for the life"])

# ------------------------------------------------------------------ Q788: a turn on one strand, light's dial, and the words of three-phase power
print("Q788. One whole turn on one of N alike strands")
out["strands"] = {}
for n in range(2, 7):
    load = np.array([F(1)] + [F(0)] * (n - 1))
    common = sum(load) / n
    rest = load - common
    step = cmath.exp(2j * math.pi / n)
    sets = [sum(float(x) * step ** (k * j) for j, x in enumerate(load)) / n for k in range(n)]       # Fortescue's sets
    after = [cmath.exp(2j * math.pi * float(x)) for x in rest]                                      # what the turn does to the strands among themselves
    assert sum(rest) == 0 and all(abs(a - cmath.exp(-2j * math.pi / n)) < 1e-12 for a in after)     # the same for each strand: the strands' own center
    out["strands"][n] = dict(light=str(common), sets=[abs(s) for s in sets])
    print("  N = %d: light's dial moves by %s of a turn; the strands among themselves by the same for every one, -1/%d; sets: in step %.3f, turning %s" % (n, common, n, abs(sets[0]), np.round(np.abs(sets[1:]), 3)))
charges = {name: sum(F(x) for x in load) / 3 for name, load in {"up": (1, 1, 0), "down": (0, 0, -1)}.items()}
assert charges == {"up": F(2, 3), "down": F(-1, 3)} and all(c % 1 == F(2, 3) for c in charges.values())
print("  2/3 and -1/3 leave the same remainder:", {k: str(v % 1) for k, v in charges.items()})
turn = [sum(cmath.exp(2j * math.pi * k * j / 3) for j in range(3)) / 3 for k in range(3)]             # one unit on each phase
out["one on each phase"] = [abs(x) for x in turn]
print("  one unit on each of three phases: in step %.3f, turning %.0e and %.0e" % tuple(out["one on each phase"]))

# ------------------------------------------------------------------ Q789: the loads as arrows
print("Q789. The loads of N alike strands with sum nought, as arrows")
out["arrows"] = {}
for n in range(3, 7):
    arrows = np.eye(n) - 1 / n
    unit = arrows / np.linalg.norm(arrows[0])
    seen = unit[:-1] - np.outer(unit[:-1] @ unit[-1], unit[-1])                                        # the others, seen along the last one
    seen /= np.linalg.norm(seen[0])
    out["arrows"][n] = dict(share=float(unit[0] @ unit[1]), seen=float(np.degrees(np.arccos(max(-1.0, seen[0] @ seen[1])))), room=n - 2)
    print("  %d strands: each has %.4f of its load along any other; seen along one of them the other %d stand %.2f degrees apart, in %d dimensions" % (n, out["arrows"][n]["share"], n - 1, out["arrows"][n]["seen"], n - 2))

# ------------------------------------------------------------------ alike beats that balance: how many angles are left loose
print("Alike beats that push each other and add to nought: angles left loose, besides the turn of all together")
out["loose"] = {}
for n in range(2, 8):
    beats = np.exp(2j * np.pi * np.arange(n) / n)
    slope = np.array([(1j * beats).real, (1j * beats).imag])                                          # how the sum moves if one beat is turned
    out["loose"][n] = int(n - np.linalg.matrix_rank(slope, tol=1e-9) - 1)
print(" ", out["loose"])
rng = np.random.default_rng(1)
worst = 0
for _ in range(2000):                                         # four alike beats that add to nought are always two opposite pairs
    a, b = rng.uniform(0, 2 * np.pi, 2)
    first = np.exp(1j * a) + np.exp(1j * b)
    size, along = abs(first), np.angle(-first)
    four = [np.exp(1j * a), np.exp(1j * b), np.exp(1j * (along + np.arccos(size / 2))), np.exp(1j * (along - np.arccos(size / 2)))]
    assert abs(sum(four)) < 1e-9
    worst = max(worst, min(abs(four[0] + four[k]) + abs(sum(four) - four[0] - four[k]) for k in (1, 2, 3)))
out["four are two pairs, worst miss"] = worst
print("  four that balance are always two opposite pairs: worst miss in 2,000 tries %.0e" % worst)

# ------------------------------------------------------------------ sizes and weights set against each other
out["weights"] = dict(muon=206.768, proton=1836.153, tau=3477.23, folds={n: n * n for n in (3, 5, 7)})
out["light at a proton's size, MeV"] = 1.43996 / radius
print("weights in electrons: muon 206.8, proton 1836.2, tau 3477.2; a line of fixed length without a bend of its own, laid in 3, 5, 7 loops: 9, 25, 49 times its bending energy")
print("light's push between two whole charges at a proton's radius: %.2f MeV" % out["light at a proton's size, MeV"])
json.dump(out, open("sums.json", "w"), indent=1, default=str)
