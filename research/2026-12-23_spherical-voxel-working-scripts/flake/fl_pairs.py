"""One quark with one antiquark: counts every flake by the turns at its corners and the rings at its bends, and works out what has to be set by hand. Counts and arithmetic only.
A corner turns the edge by 2, 1, -1 or -2 sixths of a turn. A ring of m voxels in place of six takes 6 - m sixths out of the layer. Together they make six sixths. A corner or a ring holds two thirds of a unit for each of its sixths, up to whole units.
Usage: fl_pairs.py        Writes pairs.json here."""
import json, math, os
from itertools import combinations_with_replacement as sets

HERE = os.path.dirname(os.path.abspath(__file__)); third = lambda s: 2 * s % 3                    # 0 for whole units, 1 for a third over, 2 for a third short


def flakes(rings, corners=8, bends=4):
    """Every flake, as (turns, rings), whose corners and bends make up six sixths."""
    for b in range(bends + 1):
        for ring in sets(rings, b):
            for c in range(corners + 1):
                for turn in sets((2, 1, -1, -2), c):
                    if sum(turn) + sum(6 - m for m in ring) == 6: yield turn, ring


def pairs():
    out = {}
    for name, rings in (("no bend", ()), ("rings that can have their ports up and down in turn, of 4, 8, 10 or 12", (4, 8, 10, 12)), ("a ring of 3 let in", (3, 4, 8, 10, 12)), ("rings of 3, 5, 7 and 9 let in", (3, 4, 5, 7, 8, 9, 10, 12)), ("a ring of 2 let in, two voxels joined twice", (2, 4, 8, 10, 12))):
        n = 0; one = []; even = None
        for turn, ring in flakes(rings, bends=4 if rings else 0):
            n += 1; loose = [third(t) for t in turn] + [third(6 - m) for m in ring]; up, down = loose.count(1), loose.count(2)
            if up == down == 1: one.append({"turns": turn, "rings": ring})
            if up == down and up and (even is None or up < even[0]): even = (up, {"turns": turn, "rings": ring})
        one.sort(key=lambda x: (len(x["rings"]), len(x["turns"]))); out[name] = {"flakes counted": n, "with one third and one third of the other sign and nothing else loose": len(one), "the plainest of them": one[:4], "fewest of each where there are as many of one as of the other": even}
    return out


def by_hand(l=5e-28):
    """What a three-cornered flake as large as a proton asks for, in parts of the medium's own scale, at a voxel spacing of l metres."""
    hc, alpha, r, pull, mp, up, down = 1.973269804e-7, 1 / 137.035999, .8409e-15, .89e9 / 1e-15, 938.272e6, 2.16e6, 4.70e6      # eV m, one, m, eV/m, eV, eV, eV
    own = hc / l; side, area = math.sqrt(3) * r, 3 * math.sqrt(3) / 4 * r * r; step = math.sqrt(8 / 3) * l; units = 2 * area / (math.sqrt(3) / 2 * step ** 2); field = lambda q, a: q * q * alpha * hc / 2 / a
    return {"the medium's own scale, eV": own, "side, m": side, "steps to a side": side / step, "units that have passed": units, "what a unit may cost more on one side, eV": mp / units, "in parts of the own scale": mp / units / own,
            "an edge's cost for a step, eV, a pair having two": pull / 2 * step, "the edge in parts of the own scale": pull / 2 * step / own, "field of 2/3 within a spacing, eV": field(2 / 3, l), "over an up quark": field(2 / 3, l) / up, "field of 1/3 within a spacing, eV": field(1 / 3, l), "over a down quark": field(1 / 3, l) / down,
            "field of 2/3 within 4.3e-19 m, eV": field(2 / 3, 4.3e-19), "that over an up quark": field(2 / 3, 4.3e-19) / up, "field of 1/3 within 4.3e-19 m, eV": field(1 / 3, 4.3e-19), "and that over a down quark": field(1 / 3, 4.3e-19) / down, "the proton in parts of the own scale": mp / own, "a pion in parts of the own scale": 135e6 / own}


def push(l=5e-28, at_z=.118, mz=91.1876e9, top=172.6e9, bottom=4.18e9, charm=1.27e9):
    """The strong push's strength at the voxel's scale, followed up in second order from what is measured at the Z, and how far the proton's weight moves with it. The proton's weight goes as the energy at which the push grows to a given strength below the charm quark; the heavy quarks' weights are held."""
    up = 1.973269804e-7 / l

    def run(a, start, stop, kinds, steps=20000):
        b0, b1 = (33 - 2 * kinds) / 12 / math.pi, (153 - 19 * kinds) / 24 / math.pi ** 2; h = 2 * math.log(stop / start) / steps; f = lambda a: -b0 * a * a - b1 * a ** 3
        for _ in range(steps): k = f(a); a += h * f(a + h * k / 2)
        return a

    def grows(a_top, strong=.6):
        """The energy at which the push has grown to the given strength, starting from the voxel's scale."""
        a = run(a_top, up, top, 6); a = run(a, top, bottom, 5); a = run(a, bottom, charm, 4); b0, b1 = 27 / 12 / math.pi, (153 - 57) / 24 / math.pi ** 2; t = 0; h = -1e-4
        while a < strong: f = lambda a: -b0 * a * a - b1 * a ** 3; k = f(a); a += h * f(a + h * k / 2); t += h
        return charm * math.exp(t / 2)

    a = run(run(at_z, mz, top, 5), top, up, 6); e = [grows(a * (1 + x)) for x in (-.01, 0, .01)]
    return {"strength at the voxel's scale": a, "energy at which it has grown to 0.6, eV": e[1], "one per cent less moves that by": e[0] / e[1] - 1, "one per cent more moves it by": e[2] / e[1] - 1}


if __name__ == "__main__":
    r = {"pairs": pairs(), "set by hand at 5e-28 m": by_hand(), "set by hand at 5.5e-31 m": by_hand(5.5e-31), "the strong push": push(), "the strong push at 5.5e-31 m": push(5.5e-31)}; json.dump(r, open(os.path.join(HERE, "pairs.json"), "w"), indent=1)
    for k, v in r.items():
        print("==", k)
        for a, b in v.items(): print("  ", a, ":", b)
