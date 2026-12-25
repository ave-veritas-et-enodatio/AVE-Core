"""Q792 to Q799: a proton with an electron in it, held against what is measured of a neutron, and the ways a proton can take an electron in.
Writes sums.json. Paper sums only: adding spins, one wave in a round box, small lists. Lengths in fm, energies in MeV."""
import itertools, json, os
from collections import Counter
from fractions import Fraction as F
from math import cos, exp, pi, sin, sqrt, tan

HC, ALPHA = 197.3269804, 1 / 137.035999                    # Planck's constant times light's speed; light's strength (both inputs)
ME, MP, MN = 0.51099895, 938.27208816, 939.56542052
HZ = 2.417989242e20                                         # hertz to one MeV
R, RP = 0.84, 0.8409                                        # the ball the electron is held in; the proton's charge radius
A0 = HC / (ALPHA * ME)
half = F(1, 2)


def totals(n):
    """All total spins that n halves can have, with how often each comes."""
    have = Counter({F(0): 1})
    for _ in range(n):
        new = Counter()
        for s, k in have.items():
            for t in ({s + half, abs(s - half)}):
                new[t] += k
        have = new
    return have


def simpson(f, a, b, n=4000):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


def root(f, a, b):
    fa = f(a)
    for _ in range(200):
        m = (a + b) / 2
        fm = f(m)
        if (fm > 0) == (fa > 0):
            a, fa = m, fm
        else:
            b = m
    return (a + b) / 2


out = {}

# Q792: halves
spin = {n: sorted(totals(n)) for n in range(1, 22)}
out["spin"] = {str(n): [str(s) for s in v] for n, v in spin.items()}
out["a half is possible"] = [n for n, v in spin.items() if half in v]
nuclei = {"deuteron": (1, 2, F(1)), "helium-3": (2, 3, half), "helium-4": (2, 4, F(0)), "lithium-6": (3, 6, F(1)), "carbon-13": (6, 13, half), "nitrogen-14": (7, 14, F(1))}
out["nuclei"] = {k: {"halves with electrons inside": a + a - z, "allowed": measured in spin[a + a - z] if a + a - z < 22 else (measured - F(a + a - z, 2)).denominator == 1,
                     "halves with neutrons": a, "allowed so": measured in spin[a], "neutrons": a - z} for k, (z, a, measured) in nuclei.items()}
link = [(p, q, l) for p in range(-4, 5) for q in range(-4, 5) for l in range(-4, 5)]
out["threading changes odd or even"] = sum((p + q + 2 * l) % 2 != (p + q) % 2 for p, q, l in link)

# Q793 and Q794: one electron wave in a round box with hard walls. g is the large part, f the small one
mr = ME * R / HC


def wall(x, mr):
    e = sqrt(x * x + mr * mr)
    return tan(x) - x / (1 - mr - e)


x0 = root(lambda x: wall(x, 0.0), 1.9, 2.2)
x1 = root(lambda x: wall(x, mr), 1.9, 2.2)


def parts(x, mr):
    """The two parts of the wave at u = r/R."""
    e = sqrt(x * x + mr * mr)
    k = x / (e + mr)
    return (lambda u: sin(x * u) / (x * u) if u else 1.0), (lambda u: k * (sin(x * u) / (x * u) ** 2 - cos(x * u) / (x * u)) if u else 0.0), e


g, f, e1 = parts(x1, mr)
norm = simpson(lambda u: (g(u) ** 2 + f(u) ** 2) * u * u, 0, 1)
density = lambda u: (g(u) ** 2 + f(u) ** 2) * u * u / norm
moment = 2 / 3 * simpson(lambda u: 2 * g(u) * f(u) * u ** 3, 0, 1) / norm / 2 * R                 # in e times fm
nuclear = HC / (2 * MP)
out["box"] = {"x without weight": x0, "x": x1, "energy": e1 * HC / R, "moment eR": moment / R, "moment by the published formula": (4 * x0 - 3) / (12 * x0 * (x0 - 1)),
              "moment in nuclear units": moment / nuclear, "rms over R": sqrt(simpson(lambda u: density(u) * u * u, 0, 1))}
out["free electron in nuclear units"] = 1.00115965 * MP / ME
P, E = 2.7928473, -moment / nuclear
out["proton and electron only"] = {"0": 0.0, "1": P + E}
table = ((P, -E / sqrt(3)), (-E / sqrt(3), -P / 3 + 2 * E / 3))                                     # electron and antineutrino as 0, and as 1, against the proton
mid, gap = (table[0][0] + table[1][1]) / 2, sqrt(((table[0][0] - table[1][1]) / 2) ** 2 + table[0][1] ** 2)
out["with an antineutrino"] = {"pair 0": table[0][0], "pair 1": table[1][1], "least": mid - gap, "most": mid + gap}

# the electric pull, for three shapes of proton with the same mean square radius
b, ball = R / sqrt(12), R * sqrt(5 / 3)
shapes = {"dot": lambda r: 1 / r, "even ball": lambda r: (3 - (r / ball) ** 2) / (2 * ball) if r < ball else 1 / r,
          "thinning out": lambda r: (1 - (1 + r / (2 * b)) * exp(-r / b)) / r}
out["pull"] = {k: ALPHA * HC * simpson(lambda u: density(u) * v(u * R) if u else 0.0, 0, 1) for k, v in shapes.items()}
loop = ME * (HC / ME) / R
over = MN - MP - ME
out["weight"] = {"loop": loop, "neutron over proton and electron": over, "neutron over proton": MN - MP, "wave: one part in": (e1 * HC / R - ME) / over, "loop: one part in": (loop - ME) / over}

# Q795: the same pull on the electron of a hydrogen atom
inside = {n: simpson(w, 0, R / A0, 200) for n, w in ((1, lambda r: 4 * r * r * exp(-2 * r)), (2, lambda r: r * r * (2 - r) ** 2 * exp(-r) / 8))}


def scattering(V):
    """Scattering length of a well of depth V and radius R for an electron at rest, both parts of its wave matched at the edge."""
    k = sqrt((ME + V) ** 2 - ME ** 2) / HC
    L = 2 * ME / (2 * ME + V) * (k * R / tan(k * R) - 1)
    return R * L / (1 + L), 1 + L


V = 480.0
a, _ = scattering(V)
hartree = ALPHA ** 2 * ME
out["hydrogen"] = {"inside 1S": inside[1], "inside 2S": inside[2], "2S MHz, time times depth": V * inside[2] * HZ / 1e6, "scattering length": a,
                   "2S MHz, matched": abs(hartree * a / (4 * A0)) * HZ / 1e6, "1S MHz, time times depth": V * inside[1] * HZ / 1e6, "1S MHz, matched": abs(hartree * 2 * a / A0) * HZ / 1e6,
                   "just holds an electron at MeV": root(lambda v: scattering(v)[1], 500.0, 737.0)}
size = lambda r: ALPHA ** 4 * ME * (r * ME / HC) ** 2 / 12 * HZ / 1e6
out["hydrogen"].update({"proton's size MHz": size(RP), "off by, 0.833 against 0.8409 MHz": size(RP) - size(0.833)})
out["hydrogen"]["share that could hide"] = 0.01 / out["hydrogen"]["2S MHz, time times depth"]

# Q796: the layout
r2n = -0.1155
need = sqrt(RP ** 2 - r2n)
out["layout"] = {"electron in the very middle": RP ** 2, "spread needed": need, "electron spread in the ball": RP ** 2 - (out["box"]["rms over R"] * R) ** 2,
                 "energy at that spread": x0 * HC / (need / out["box"]["rms over R"])}

# Q797: squares of charges, proton less neutron
u, d, e = F(2, 3), F(-1, 3), F(-1)
sq = lambda c: sum(F(q) ** 2 for q in c)
hn = {"u": F(1 + 1 + 0, 3), "d": F(0 + 0 + 1, 3)}                                                    # Han and Nambu: squares averaged over the three colors, u (1,1,0), d (0,0,-1)
whole = {"%s to %s" % (p, n): sq(p) - sq(n) for p, n in (((1, 1, -1), (1, 0, -1)), ((1, 0, 0), (0, 0, 0)), ((1, 0, 0), (1, 0, -1)))}
out["squares"] = {"thirds": str(sq((u, u, d)) - sq((u, d, d))), "proton with an electron": str(sq((u, u, d)) - sq((u, u, d, e))), "whole loops": {k: str(v) for k, v in whole.items()},
                  "trading": str(2 * hn["u"] + hn["d"] - hn["u"] - 2 * hn["d"]), "measured": [0.235, 0.026]}

# Q798: swaps. An end is (strand, label); strands 1 to 3 have a share of 1/6, strand 4 of -1/2; the label adds or takes a half
charge = lambda s: (F(1, 6) if s[0] < 4 else -half) + (half if s[1] == "up" else -half)
proton = ((1, "up"), (2, "up"), (3, "down"))
electron = (4, "down")
is_neutron = lambda s: sorted(x[0] for x in s) == [1, 2, 3] and sorted(x[1] for x in s) == ["down", "down", "up"]
swaps = []
for i in range(3):
    for what in ("label", "strand"):
        q = proton[i]
        new_q, new_e = ((q[0], electron[1]), (electron[0], q[1])) if what == "label" else ((electron[0], q[1]), (q[0], electron[1]))
        ends = sorted([x for j, x in enumerate(proton) if j != i] + [new_q, new_e])
        nucleon, lepton = [x for x in ends if x[0] < 4], [x for x in ends if x[0] == 4]
        swaps.append({"end": i + 1, "what": what, "ends": ends, "neutron": is_neutron(nucleon), "lepton charge": str(charge(lepton[0])), "crosses over": str(abs(charge(new_e) - charge(electron))),
                      "charge kept": sum(map(charge, ends)) == sum(map(charge, proton)) + charge(electron), "ends kept": len(ends) == 4})
out["swaps"] = swaps
out["label and strand give the same"] = all(a["ends"] == b["ends"] for a, b in zip(swaps[::2], swaps[1::2]))
magnet = lambda pair, odd: F(4, 3) * sum(pair, F(0)) / 2 - F(1, 3) * odd                            # two alike and one odd, spin a half, equal weights
out["magnets"] = {"thirds": float(magnet((d, d), u) / magnet((u, u), d)), "loops +,+,- to +,0,-": float(magnet((F(0), F(-1)), F(1)) / magnet((F(1), F(1)), F(-1))),
                  "loops +,0,0 to 0,0,0": 0.0, "loops +,0,0 to +,0,-": float(magnet((F(0), F(-1)), F(1)) / magnet((F(1), F(0)), F(0))), "measured": -1.9130427 / P}
out["three loops with charge 0"] = sorted({tuple(sorted(c, reverse=True)) for c in itertools.product((1, 0, -1), repeat=3) if sum(c) == 0})
out["three charged loops with charge 0"] = sum(sum(c) == 0 for c in itertools.product((1, -1), repeat=3))

# Q799: energy and momentum
Ee = (MN ** 2 + ME ** 2 - MP ** 2) / (2 * MN)
pe = sqrt(Ee ** 2 - ME ** 2)
top = Ee - ME


def spectrum(T):
    """How often the electron comes with the energy T when an antineutrino shares it (standard, with the proton's pull)."""
    w = T + ME
    p = sqrt(max(w * w - ME * ME, 0.0))
    eta = 2 * pi * ALPHA * w / p if p else 0.0
    pull = eta / (1 - exp(-eta)) if eta else 1.0
    return p * w * (top - T) ** 2 * pull


tiny = 1e-9
total = simpson(spectrum, tiny, top)
out["decay"] = {"over": over, "electron alone MeV": top, "recoil keV": (over - top) * 1e3, "shared: mean": simpson(lambda t: t * spectrum(t), tiny, top) / total,
                "shared: below half": simpson(spectrum, tiny, top / 2) / total, "shared: within 1 per cent of the top": simpson(spectrum, 0.99 * top, top) / total}
pf = sqrt((MN - MP) ** 2 - ME ** 2)
n = (pf / HC) ** 3 / (3 * pi ** 2)
out["squeezing electrons onto protons"] = {"electrons apart fm": n ** (-1 / 3), "grams per cm3": n * 1e39 * MP * 1.78266192e-27}

json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sums.json"), "w"), indent=1, default=str)
print(json.dumps(out, indent=1, default=str))
