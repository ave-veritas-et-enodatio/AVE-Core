"""The figures of ne_sums.py a second way: spins as matrices, the wave stepped out from the middle, hydrogen's shift from the overlap of the two waves, swaps as moves in a list of filled places.
Writes check.json. Lengths in fm, energies in MeV."""
import itertools, json, os
import numpy as np

HC, ALPHA = 197.3269804, 1 / 137.035999
ME, MP, MN = 0.51099895, 938.27208816, 939.56542052
HZ = 2.417989242e20
R, RP = 0.84, 0.8409
A0 = HC / (ALPHA * ME)
here = os.path.dirname(os.path.abspath(__file__))
first = json.load(open(os.path.join(here, "sums.json")))
out = {}

# spins: total spin of n halves from the square of the sum of their matrices
S = [np.array(m, complex) / 2 for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]


def on(i, n, m):
    a = np.eye(1)
    for j in range(n):
        a = np.kron(a, m if j == i else np.eye(2))
    return a


def square(n):
    return sum(sum(on(i, n, m) for i in range(n)) @ sum(on(i, n, m) for i in range(n)) for m in S)


found = {}
for n in range(1, 8):
    w = np.linalg.eigvalsh(square(n))
    found[n] = sorted({round(2 * (-0.5 + (0.25 + max(x, 0)) ** 0.5)) for x in w})
    assert ["%d/2" % s if s % 2 else str(s // 2) for s in found[n]] == first["spin"][str(n)], (n, found[n])
out["twice the total spin"] = found

# the magnet of proton, electron and antineutrino: largest and smallest in all states with a half in total
P, E = 2.7928473, -first["box"]["moment in nuclear units"]
Z = 2 * S[2]
M = P * on(0, 3, Z) + E * on(1, 3, Z)
s2, sz = square(3), sum(on(i, 3, S[2]) for i in range(3))
w, v = np.linalg.eigh(s2 + 10 * sz)                                                     # 0.75 + 5 marks total a half pointing up
keep = v[:, np.isclose(w, 5.75)]
ends = np.linalg.eigvalsh(keep.conj().T @ M @ keep)
out["with an antineutrino"] = [float(ends[0]), float(ends[-1])]
assert keep.shape[1] == 2 and abs(ends[0] - first["with an antineutrino"]["least"]) < 1e-9 and abs(ends[-1] - first["with an antineutrino"]["most"]) < 1e-9


# the wave in the box, stepped out from the middle: G' = G/r + (W+m)F, F' = -F/r - (W-m)G, edge where both parts are alike
def step(rhs, y, r, h):
    k1 = rhs(r, y); k2 = rhs(r + h / 2, y + h / 2 * k1); k3 = rhs(r + h / 2, y + h / 2 * k2); k4 = rhs(r + h, y + h * k3)
    return y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)


def wave(W, V, edge, n=4000):
    """Large and small part from the middle to the edge, for the energy W (rest energy in it) and a pull V(r) >= 0."""
    m = ME / HC
    rhs = lambda r, y: np.array([y[0] / r + ((W + V(r)) / HC + m) * y[1], -y[1] / r - ((W + V(r)) / HC - m) * y[0]])
    r0 = 1e-6
    r = np.linspace(r0, edge, n + 1)
    y = np.zeros((n + 1, 2))
    y[0] = [r0, -((W + V(r0)) / HC - m) * r0 ** 2 / 3]
    for i in range(n):
        y[i + 1] = step(rhs, y[i], r[i], r[i + 1] - r[i])
    return r, y[:, 0], -y[:, 1]


def simpson(x, f):
    h = x[1] - x[0]
    return h / 3 * (f[0] + f[-1] + 4 * f[1:-1:2].sum() + 2 * f[2:-1:2].sum())


lo, hi = 400.0, 560.0
for _ in range(50):
    W = (lo + hi) / 2
    r, G, Fs = wave(W, lambda r: 0.0, R, 800)
    lo, hi = (W, hi) if G[-1] > Fs[-1] else (lo, W)
r, G, Fs = wave(W, lambda r: 0.0, R)
norm = simpson(r, G ** 2 + Fs ** 2)
moment = 2 / 3 * simpson(r, G * Fs * r) / norm
out["box energy"], out["moment in nuclear units"] = W, moment / (HC / (2 * MP))
out["rms over R"] = float(np.sqrt(simpson(r, (G ** 2 + Fs ** 2) * r ** 2) / norm)) / R
assert abs(W / first["box"]["energy"] - 1) < 1e-6 and abs(out["moment in nuclear units"] / first["box"]["moment in nuclear units"] - 1) < 1e-5
assert abs(out["rms over R"] - first["box"]["rms over R"]) < 1e-5

# the electric pull, by adding up pairs of thin shells
rho_e = (G ** 2 + Fs ** 2) / norm
b, ball = R / 12 ** 0.5, R * (5 / 3) ** 0.5
s = np.linspace(1e-6, 12 * b, 6001)
shapes = {"even ball": np.where(s < ball, s ** 2, 0.0), "thinning out": s ** 2 * np.exp(-s / b)}
r_c, e_c = r[::4], rho_e[::4]
for name, rho in shapes.items():
    rho = rho / np.trapezoid(rho, s)
    pot = np.array([np.trapezoid(rho / np.maximum(s, x), s) for x in r_c])
    out["pull, " + name] = float(ALPHA * HC * np.trapezoid(e_c * pot, r_c))
    assert abs(out["pull, " + name] / first["pull"][name] - 1) < 2e-3, name

# hydrogen: the shift is exactly the overlap of the wave without and the wave with the well, times its depth. The proton is an even ball here
coulomb = lambda r: ALPHA * HC * ((3 - (r / ball) ** 2) / (2 * ball) if r < ball else 1 / r)
edge = 40.0
W0 = ME * (1 - ALPHA ** 2 / 8)                                                          # the second level, its own shift is far below what counts here


def shift(depth):
    """Second level of hydrogen with a well of this depth inside R."""
    ra, Ga, Fa = wave(W0, lambda r: coulomb(r) + (depth if r < R else 0.0), R, 3000)
    rb, Gb, Fb = wave(W0, coulomb, R, 3000)
    m = ME / HC
    rhs = lambda r, y: np.array([y[0] / r + ((W0 + coulomb(r)) / HC + m) * y[1], -y[1] / r - ((W0 + coulomb(r)) / HC - m) * y[0]])
    ya, yb = np.array([Ga[-1], -Fa[-1]]), np.array([Gb[-1], -Fb[-1]])
    grid = np.linspace(R, edge, 6001)
    for i in range(6000):
        ya, yb = step(rhs, ya, grid[i], grid[i + 1] - grid[i]), step(rhs, yb, grid[i], grid[i + 1] - grid[i])
    # outside, the wave without the well is hydrogen's own, with the density at the middle that the textbook gives: G = N r near the middle
    free = simpson(rb, Gb * Ga + Fb * Fa) * depth                                       # overlap inside, in units of the two slopes at the middle
    slope_b = yb[0] / edge * (1 + ME / HC * ALPHA * edge)                               # the slope that the outside wave seems to start with (first order in edge over atom)
    slope_a = ya[0] / edge * (1 + ME / HC * ALPHA * edge)
    density = 1 / (2 * A0 ** 3)                                                         # 4 pi times the density of the second level at the middle
    return free / (slope_a * slope_b) * density * HZ / 1e6


out["2S MHz, small well scaled to 480"] = shift(0.01) * 48000
out["2S MHz, 480"] = shift(480.0)
assert abs(out["2S MHz, small well scaled to 480"] / first["hydrogen"]["2S MHz, time times depth"] - 1) < 0.02
assert abs(out["2S MHz, 480"] / first["hydrogen"]["2S MHz, matched"] - 1) < 0.02

# swaps, as moves of one unit between places that are filled or not: eight kinds of end, four of them filled
kinds = [(s, l) for s in (1, 2, 3, 4) for l in ("up", "down")]
start = frozenset({(1, "up"), (2, "up"), (3, "down"), (4, "down")})


def reach(what):
    """All sets of ends that one swap leads to: two ends of the start go, two others with the same strands and the same labels between them come."""
    new = set()
    for a, b in itertools.combinations(sorted(start), 2):
        for c, d in itertools.combinations(kinds, 2):
            if sorted((c[0], d[0])) == sorted((a[0], b[0])) and sorted((c[1], d[1])) == sorted((a[1], b[1])) and 4 in (a[0], b[0]):
                after = (start - {a, b}) | {c, d}
                if len(after) == 4:
                    new.add(frozenset(after))
    return new


ends_after = [sorted(x) for x in reach("any")]
neutrons = [x for x in ends_after if (4, "up") in x]
out["what one swap leads to"] = {"all": len(ends_after), "a neutron and a neutrino": len(neutrons)}
assert len(neutrons) == 2 and all(sum(l == "down" for s, l in x if s < 4) == 2 for x in neutrons)
assert {tuple(x) for x in neutrons} == {tuple(tuple(e) for e in s["ends"]) for s in first["swaps"] if s["neutron"]}

# two tellings of one swap: the labels change places, or the strands do. For left halves both are one formula, up to the sign that two ends of one kind bring when their places are swapped
I2, O2 = np.eye(2), np.zeros((2, 2))
pauli = [2 * m for m in S]
gamma = [np.block([[O2, I2], [I2, O2]])] + [np.block([[O2, m], [-m, O2]]) for m in pauli]
g5 = np.diag([-1, -1, 1, 1])
left, right = (np.eye(4) - g5) / 2, (np.eye(4) + g5) / 2
rng = np.random.default_rng(1937)


def both(first_hand, second_hand):
    """(a b)(c d) against (a d)(c b), currents put together over time and space, for drawn numbers in all four waves."""
    a, b, c, d = (rng.normal(size=4) + 1j * rng.normal(size=4) for _ in range(4))
    bar = lambda x: x.conj() @ gamma[0]
    one = sum(k * (bar(a) @ G @ first_hand @ b) * (bar(c) @ G @ second_hand @ d) for k, G in zip((1, -1, -1, -1), gamma))
    two = sum(k * (bar(a) @ G @ second_hand @ d) * (bar(c) @ G @ first_hand @ b) for k, G in zip((1, -1, -1, -1), gamma))
    return one, two


pairs = [both(left, left) for _ in range(200)]
out["label swap over strand swap, left halves"] = [float(max(abs(x / y + 1) for x, y in pairs))]
assert max(abs(x / y + 1) for x, y in pairs) < 1e-9
mixed = [abs(x / y) for x, y in (both(left, right) for _ in range(200))]
out["the same with one right half: from, to"] = [float(min(mixed)), float(max(mixed))]
assert max(mixed) / min(mixed) > 10

# the decay: the electron alone, by the momentum that both share
lo, hi = 0.0, 3.0
for _ in range(200):
    p = (lo + hi) / 2
    lo, hi = (p, hi) if (ME ** 2 + p * p) ** 0.5 + (MP ** 2 + p * p) ** 0.5 < MN else (lo, p)
out["recoil keV"] = ((MP ** 2 + p * p) ** 0.5 - MP) * 1e3
assert abs(out["recoil keV"] - first["decay"]["recoil keV"]) < 1e-3

json.dump(out, open(os.path.join(here, "check.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
print("all second ways agree")
