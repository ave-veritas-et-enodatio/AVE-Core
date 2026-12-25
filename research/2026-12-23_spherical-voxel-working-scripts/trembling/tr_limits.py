"""Q1824, Q1825, Q1826, Q1828 and Q1829: how much of an uneven foam's split may stand still, how much may change by chance, and
how slow the foam's own motions may be, from what is measured.

The split of a half unit at the corners of foams without order, and what is left of it over long ways, are read from the outputs
of the step before (twoends/out/numbers.json). Everything here is a closed formula or one sum over the size of a kick.
Usage: tr_limits.py. Writes out/limits.json."""
import json
import os
from pathlib import Path

import numpy as np
from scipy.special import erf

HERE = Path(__file__).resolve().parent
OUT = Path(os.environ.get("TR_OUT", HERE / "out"))
BEFORE = Path(os.environ.get("AVE_SCRIPTS", HERE.parent)) / "twoends" / "out" / "numbers.json"

H, E, C, G = 6.62607015e-34, 1.602176634e-19, 299792458.0, 6.67430e-11
HBAR = H / (2 * np.pi)
U, ME = 1.66053906660e-27, 9.1093837015e-31                     # an atom's unit of weight and an electron, kg
YEAR, LIGHT_YEAR = 3.15576e7, 9.4607e15
PLANCK = (HBAR * G / C ** 3) ** .5
SIZES = {"the Planck length": PLANCK, "2.4 Planck lengths": 2.4 * PLANCK, "4.7 Planck lengths": 4.7 * PLANCK, "1e-31 m": 1e-31, "3.5e-29 m": 3.5e-29}
OURS = 3.7e5                                                    # m/s, our pace against the sky
QUARKS = .33                                                    # the quarks' share in a nucleon's spin
HALF = .75                                                      # s(s + 1) of one half unit

# the answer of xenon nuclei to a kick, alike for neutrons and protons: Klos and others, 2013, tables III and IV
XENON = {
    129: {"part": .264, "J": .5, "S": .329 + .010, "b": 2.2853e-15,
          "fit": [.0547144, -.146407, .180603, -.125526, .0521484, -.0126363, .00176284, -1.32501e-4, 4.23423e-6, -1.68052e-9]},
    131: {"part": .212, "J": 1.5, "S": -.272 - .009, "b": 2.2905e-15,
          "fit": [.0417857, -.111132, .171306, -.132481, .0630161, -.0177684, .00282192, -2.32247e-4, 7.81471e-6, 1.25984e-9]}}
LZ = {"tonne-years": 3.3, "events": 1220, "kicks, keV": (5.4, 50.), "seen": .5}
SNO = 9.0e29 * YEAR                                             # s, a neutron in oxygen
TANK = {"events": 12180, "days": 1489.2, "kg": 2.25e7}          # Super-Kamiokande, contained events
AXIAL = 1.0e9 * E / (HBAR * C)                                  # the size of a kick that a nucleon's spin still takes as a whole, 1/m
RAY, CRAB = 3.2e20 * E, 2.3e15 * E                              # J, the hardest cosmic ray; the electrons in the Crab
FIELD = 1.12e-8                                                 # tesla, the Crab's


def hop(d):
    return HBAR * C / (2 * d)


def strength(part, d):
    """S of the test note, J^2 m^3: the power of the split's pattern for waves much longer than d."""
    return (part["split, root of the mean square, hops"] * hop(d)) ** 2 * part["left over"] * d ** 3 / part["corners in a cube of side d"]


def spin_weight(J, S):
    """What of the split's square a nucleus feels: the quarks' share of the spins of its nucleons."""
    return QUARKS ** 2 * S ** 2 * (J + 1) / J


def knocks(S, g2, M, v=OURS):
    """Knocks a second of a slow thing by a pattern that stands still."""
    return S * g2 * M ** 2 * v / (3 * np.pi * HBAR ** 4)


def knocks_fast(S, energy):
    """The same for a thing with half a unit whose energy is far over its rest energy."""
    return S * energy ** 2 / (8 * np.pi * HBAR * (HBAR * C) ** 3)


def total(f, low, high, marks=()):
    """The sum of f(q) dq from low to high, in 160 steps of equal ratio with 24 points in each, and with the marks among the edges."""
    x, w = np.polynomial.legendre.leggauss(24)
    edges = np.unique(np.r_[np.geomspace(low, high, 161), [m for m in marks if low < m < high]])
    half = np.diff(edges)[:, None] / 2
    return float((half * w * f((edges[1:] + edges[:-1])[:, None] / 2 + half * x)).sum())


def by_chance(weight, taken, v, tau, low, high, marks=()):
    """Knocks a second by a pattern that forgets itself smoothly within tau, summed over kicks between low and high (1/m).
    weight(q): the square of the push, J^2 m^3; taken(q): what the thing takes up, as a rate, 1/s. For v = 0 the wind is left out."""
    if v:
        a = tau / 2 ** .5
        return total(lambda q: q * weight(q) * (erf((taken(q) + q * v) * a) - erf((taken(q) - q * v) * a)), low, high, marks) / (4 * np.pi * HBAR ** 2 * v)
    return total(lambda q: q * q * weight(q) * np.exp(-(taken(q) * tau) ** 2 / 2), low, high) * 2 * tau / ((2 * np.pi) ** 1.5 * HBAR ** 2)


def slow(M):
    return lambda q: HBAR * q * q / (2 * M)


def quick(m):
    rest = m * C * C / HBAR
    return lambda q: C * C * q * q / (np.sqrt((C * q) ** 2 + rest ** 2) + rest)


def answer(x):
    fit = np.array(x["fit"])
    return lambda q: np.exp(-(q * x["b"]) ** 2 / 2) * np.polyval(fit[::-1], (q * x["b"]) ** 2 / 2) / fit[0]


def lz_events(S, tau=None):
    """Events in LZ if the whole split stood still (tau None) or changed by chance within tau."""
    events = 0
    for A, x in XENON.items():
        M = A * U
        q = [np.sqrt(2 * M * k * 1e3 * E) / HBAR for k in LZ["kicks, keV"]]
        g2, form = spin_weight(x["J"], x["S"]), answer(x)
        if tau is None:
            rate = S * g2 / 3 / (2 * np.pi * HBAR ** 2 * OURS) * total(lambda k: k * form(k), *q)
        else:
            rate = by_chance(lambda k: S * g2 / 3 * form(k), slow(M), OURS, tau, *q)
        atoms = LZ["tonne-years"] * 1e3 / (131.293 * U) * x["part"]
        events += rate * atoms * YEAR * LZ["seen"]
    return events


def sno_rate(S, tau):
    """Nucleons knocked out of oxygen with more than 30 MeV, a second and for each."""
    m = 1.00866 * U
    low = np.sqrt((30e6 * E + m * C * C) ** 2 - (m * C * C) ** 2) / (HBAR * C)
    return by_chance(lambda q: S * QUARKS ** 2 * HALF / 3 / (1 + (q / AXIAL) ** 2) ** 4, quick(m), 0, tau, low, 30 * AXIAL)


def tank_rate(S, tau, d):
    """Electrons knocked to more than 100 MeV, a second and for each. A kick is not finer than the voxels."""
    rest = ME * C * C

    def weight(q):
        energy = np.sqrt((HBAR * C * q) ** 2 + rest ** 2)
        return S / 4 * (energy + rest) / (2 * energy)
    return by_chance(weight, quick(ME), 0, tau, 100e6 * E / (HBAR * C), 2 / d)


if __name__ == "__main__":
    parts = json.loads(BEFORE.read_text())["left over long ways"]
    span = lambda f: (lambda v: [float(min(v)), float(max(v))])([f(p) for p in parts.values()])
    data = {"sizes, m": SIZES, "one hop, GeV": {k: hop(d) / E / 1e9 for k, d in SIZES.items()}, "one beat, s": {k: d / C for k, d in SIZES.items()}}

    # ------------------------------------------------ Q1824
    neutron, helium, hydrogen = 1.00866 * U, 3.01493 * U, 5.29177e-11
    share = {"neutron": QUARKS, "helium-3": 2 * QUARKS * (.43 - .028)}
    data["Q1824"] = {"length of the wave over 2 pi, m": {"neutron": HBAR / (neutron * OURS), "helium-3": HBAR / (helium * OURS)}, "share of the spin that feels the split": share,
                     "seen, s": 60 * 3600., "size": {}}
    for name, d in SIZES.items():
        row = {}
        for thing, M in (("neutron", neutron), ("helium-3", helium)):
            row["spin of a " + thing + " lasts, s"] = span(lambda p: 3 * np.pi * HBAR ** 4 / (strength(p, d) * M ** 2 * OURS) / share[thing] ** 2)
            row["the same if its whole spin felt the split, s"] = span(lambda p: 3 * np.pi * HBAR ** 4 / (strength(p, d) * M ** 2 * OURS))
        row["of the split may stand still, for helium-3"] = [(t / 216000.) ** .5 for t in row["spin of a helium-3 lasts, s"]]
        row["electron in an atom like hydrogen, s"] = span(lambda p: 9 * np.pi * HBAR ** 2 * OURS * hydrogen ** 2 / strength(p, d))
        row["as the step before had it, s"] = span(lambda p: HBAR ** 2 * OURS * 1e-20 / strength(p, d))
        row["a lone electron at rest is knocked once in, s"] = span(lambda p: 1 / knocks(strength(p, d), HALF, ME))
        data["Q1824"]["size"][name] = row
    one = strength(next(iter(parts.values())), PLANCK)
    most = 2 * helium * OURS / HBAR                               # the largest kick as we see it
    ours = by_chance(lambda q: one * HALF / 3 + 0 * q, slow(helium), OURS, 1., 1e-6 * most, 2 * most, [most])
    data["Q1824"]["foam at rest against us at rest, off by"] = abs(ours / knocks(one, HALF, helium) - 1)
    calm, breeze = (by_chance(lambda q: one + 0 * q, slow(helium), v, 1e-20, 1e10, 1e16) for v in (0, 1e-3))
    assert abs(calm / breeze - 1) < 1e-6                          # the two forms of the sum agree when the wind drops

    # ------------------------------------------------ Q1825 and Q1826
    pace = {"iron": RAY / 56 / 6, "proton": RAY / 6}
    way = 3e4 * LIGHT_YEAR / C
    turn = CRAB / (E * FIELD * C) / C
    data["Q1825"], data["Q1826"] = {"kick on xenon at most, keV": 2 * 129 * U * OURS ** 2 / E / 1e3, "size": {}}, {"a quark's energy, GeV": {k: x / E / 1e9 for k, x in pace.items()}, "the ray's way, s": way, "one radian in the Crab, s": turn, "size": {}}
    for name, d in SIZES.items():
        n = span(lambda p: lz_events(strength(p, d)))
        data["Q1825"]["size"][name] = {"events if the whole split stood still": n, "at most, every event a knock": [(LZ["events"] / x) ** .5 for x in n[::-1]], "at most, ten events": [(10 / x) ** .5 for x in n[::-1]],
                                       "xenon-129 is knocked, a second": span(lambda p: knocks(strength(p, d), spin_weight(.5, .339), 129 * U))}
        data["Q1826"]["size"][name] = {**{"the hardest ray as " + k: span(lambda p: (3 * knocks_fast(strength(p, d), x) * way) ** -.5) for k, x in pace.items()},
                                       "the Crab's electrons": span(lambda p: (knocks_fast(strength(p, d), CRAB) * turn) ** -.5)}
    data["Q1825"]["a whole split could stand still from a size of, m"] = [PLANCK * x ** 2 for x in data["Q1825"]["size"]["the Planck length"]["at most, every event a knock"]]
    rock = {"part of the Earth's weight": .016, "J": 2.5, "S": .326 + .038, "M": 26.98 * U}                      # aluminium in rock
    data["Q1825"]["heat in the ground, W/kg, if the whole split stood still"] = {k: span(lambda p: rock["part of the Earth's weight"] / rock["M"] * knocks(strength(p, d), spin_weight(rock["J"], rock["S"]), rock["M"]) * rock["M"] * OURS ** 2) for k, d in SIZES.items()}
    data["Q1825"]["the Earth would have come to rest in it within, s"] = {k: [OURS ** 2 / 2 / x for x in v[::-1]] for k, v in data["Q1825"]["heat in the ground, W/kg, if the whole split stood still"].items()}

    # ------------------------------------------------ Q1828
    electrons = TANK["kg"] / (18.015 * U) * 10
    taus = np.unique(np.r_[[d / C for d in SIZES.values()], np.logspace(-44, -23, 85), np.logspace(-23, -19, 161), np.logspace(-19, 6, 26)])
    in_lz = np.array([lz_events(1., t) for t in taus]) / LZ["events"]                                                 # for a strength of 1
    in_sno = np.array([sno_rate(1., t) for t in taus]) * SNO
    assert abs(in_lz[-1] * LZ["events"] / lz_events(1.) - 1) < 1e-9
    data["Q1828"] = {}
    for name, d in SIZES.items():
        on = taus >= d / C * .999
        in_tank = np.array([tank_rate(1., t, d) for t in taus[on]]) * electrons * TANK["days"] * 86400 / TANK["events"]
        with np.errstate(divide="ignore"):
            each = {"detectors": in_lz[on] ** -.5, "nucleons": in_sno[on] ** -.5, "electrons": in_tank ** -.5}
        least = np.minimum.reduce(list(each.values()))
        ways = [strength(p, d) ** -.5 for p in parts.values()]
        both = lambda x: [float(min(ways) * x), float(max(ways) * x)]
        data["Q1828"][name] = {"a pattern lasts, s": taus[on], "share at most, strongest of the four": min(ways) * least, "share at most, weakest of the four": max(ways) * least,
                               "by each witness, weakest of the four": {k: max(ways) * x for k, x in each.items()}, "at the mildest pace": both(least.max()), "which is, s": float(taus[on][least.argmax()]),
                               "at one beat": both(least[0]), "at one beat, by nucleons alone": both(each["nucleons"][0]), "if it never changes": both(least[-1])}

    # ------------------------------------------------ Q1829
    data["Q1829"] = {}
    for who, energy in (("the hardest ray as iron", pace["iron"]), ("the hardest ray as a proton", pace["proton"]), ("the Crab's electrons", CRAB)):
        data["Q1829"][who] = {"GeV": energy / E / 1e9, "turns a second": energy / H, "one turn in at most, beats": {k: H / energy * C / d for k, d in SIZES.items()}, "exponent at most": {k: float(np.log(2 * hop(d) / energy)) for k, d in SIZES.items()}}

    # ------------------------------------------------ by hand, for the text
    S = lambda p, d: strength(p, d)
    lone = {}
    for name, d in SIZES.items():
        s = data["Q1825"]["size"][name]["at most, every event a knock"]
        # corners out of place, each with the whole split and knowing nothing of the others, in a foam that is in good order else
        lone[name] = span(lambda p: (d ** 3 / p["corners in a cube of side d"] / (LZ["events"] / lz_events(strength(p, d)) * p["left over"])) ** (1 / 3))
    data["in good order at most one corner out of place in a cube of side, m"] = lone
    data["a foam that goes along with us: split of a spin kept within 1e-10 m, Hz"] = {k: span(lambda p: (strength(p, d) / ((4 * np.pi) ** 1.5 * 1e-30)) ** .5 / H) for k, d in SIZES.items()}
    push = neutron * OURS * C / E / 1e9                          # GeV, momentum of a neutron that goes with us, times c
    data["a hand: the lowest two apart by at most, hops for a wave number of 1/d"] = 2 * 2 * 6.7e-34 / (push * .5 * QUARKS)      # quarks carry half of the momentum and a third of the spin; the states stand twice the limit apart

    OUT.mkdir(parents=True, exist_ok=True)
    plain = lambda x: x.tolist() if isinstance(x, (np.ndarray, np.generic)) else float(x)
    (OUT / "limits.json").write_text(json.dumps(data, indent=1, default=plain) + "\n")
    two = lambda v: " to ".join("%.2g" % x for x in v)
    print("Q1824 waves", {k: "%.3g" % v for k, v in data["Q1824"]["length of the wave over 2 pi, m"].items()}, "| off by %.1e" % data["Q1824"]["foam at rest against us at rest, off by"])
    for k in SIZES:
        a, b, c, w = data["Q1824"]["size"][k], data["Q1825"]["size"][k], data["Q1826"]["size"][k], data["Q1828"][k]
        print(k, "| He-3 lasts", two(a["spin of a helium-3 lasts, s"]), "s, neutron", two(a["spin of a neutron lasts, s"]), "| atom", two(a["electron in an atom like hydrogen, s"]), "before", two(a["as the step before had it, s"]), "| lone electron", two(a["a lone electron at rest is knocked once in, s"]))
        print("    LZ: events", two(b["events if the whole split stood still"]), "share", two(b["at most, every event a knock"]), "ten events", two(b["at most, ten events"]), "| ray iron", two(c["the hardest ray as iron"]), "proton", two(c["the hardest ray as proton"]), "| Crab", two(c["the Crab's electrons"]))
        print("    by chance: mildest", two(w["at the mildest pace"]), "at %.2g" % w["which is, s"], "s | one beat", two(w["at one beat"]), "nucleons alone", two(w["at one beat, by nucleons alone"]), "| never", two(w["if it never changes"]))
    for k, v in data["Q1829"].items():
        print("Q1829", k, "%.2g GeV %.2g /s" % (v["GeV"], v["turns a second"]), {a: "%.2g" % x for a, x in v["one turn in at most, beats"].items()}, {a: "%.1f" % x for a, x in v["exponent at most"].items()})
    for k in ("in good order at most one corner out of place in a cube of side, m", "a foam that goes along with us: split of a spin kept within 1e-10 m, Hz"):
        print(k, {a: two(x) for a, x in data[k].items()})
    print("free from", two(data["Q1825"]["a whole split could stand still from a size of, m"]), "m | ground", {k: two(v) for k, v in data["Q1825"]["heat in the ground, W/kg, if the whole split stood still"].items()}, "| at rest within", {k: two(v) for k, v in data["Q1825"]["the Earth would have come to rest in it within, s"].items()}, "| hand %.1e" % data["a hand: the lowest two apart by at most, hops for a wave number of 1/d"])
