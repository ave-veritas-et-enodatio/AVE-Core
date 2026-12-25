"""Q880 to Q882, Q884 and Q885: what one round of the weak push ends, what a voxel may let go of at a time, how many places that takes, what is read from outside,
and how long a hydrogen atom would last. Writes counts.json. Lists and one formula; nothing drawn by chance."""
import itertools, json, os
from fractions import Fraction as F
from math import comb, factorial, pi
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
STRANDS = ("quark 1", "quark 2", "quark 3", "lepton")
out = {}

# Q880: left-handed kinds of matter. Each family has one kind on every strand; a kind is a pair with label up and label down. A round takes one wave from every kind.
rounds = {}
for families in range(1, 7):
    kinds = [(f, s) for f in range(families) for s in STRANDS]
    lines = {s: sum(k[1] == s for k in kinds) for s in STRANDS}
    protons_and_neutrons = F(sum(v for s, v in lines.items() if s != "lepton"), 3)
    assert len(set(lines.values())) == 1 and protons_and_neutrons == lines["lepton"]
    sets = lines["lepton"]
    # any number of rounds, forward and back, followed by whatever keeps the number: which numbers of hydrogen atoms can be gone
    gone = sorted({abs(r * sets) for r in range(-4, 5)} - {0})
    rounds[families] = {"lines ended": len(kinds), "lines on each strand": sets, "sets of four": sets, "hydrogen atoms that can be gone": gone, "one can vanish": 1 in gone,
                        "the number of protons and neutrons is kept up to": sets}
out["one round of the weak push"] = rounds

# Q881: a voxel that lets go of n sets at a time. What is kept is the number of sets up to n; the round has to respect that.
out["sets at a time that allow the round"] = {f: {"n": [n for n in range(1, 7) if f % n == 0], "of these with one hydrogen atom safe": [n for n in range(1, 7) if f % n == 0 and 1 % n != 0]} for f in range(1, 7)}


def fillings(places, strands=4):
    """Lines led out of a voxel, each place empty or with one line, out or in: number of ways by the sum on each strand and by the number of places taken."""
    size = 2 * places + 1
    ways = np.zeros((places + 1,) + (size,) * strands)
    ways[(0,) + (places,) * strands] = 1
    for step in range(places):
        new = ways.copy()
        for axis in range(1, strands + 1):
            for turn in (1, -1):
                new[1:] += np.roll(ways, turn, axis)[:-1]      # nothing reaches the rim before the last step
        ways = new
    return ways


# Q882: most sets that can end on one voxel, by lanes; and the strands that fit when every family ends one line on each
PORTS = 4
most = {}
for lanes in (1, 2, 3):
    ways = fillings(PORTS * lanes)
    mid = PORTS * lanes
    most[lanes] = {"places": mid, "ways to end this many sets at once": {n: int(ways[(slice(None),) + (mid + n,) * 4].sum()) for n in range(1, lanes + 2) if mid + n < ways.shape[1]}}
    if lanes == 3:                                              # by hand: twelve places, three lines of each strand
        assert most[3]["ways to end this many sets at once"][3] == factorial(12) // factorial(3) ** 4
out["one voxel with four ports"] = most
fits = {}
for reading, before_and_after in (("an electron is a line's end and nothing besides", 1), ("a voxel has standing charges of its own, half before and half after", 2)):
    fits[reading] = {}
    for lanes in range(1, 7):
        need = lambda strands, families: strands * -(-families // before_and_after)
        fits[reading][lanes] = {"%d families" % f: [N for N in range(4, 26, 2) if need(N, f) <= PORTS * lanes] for f in (1, 2, 3)}
out["numbers of strands that fit, even and four at least"] = fits
out["one line to a port, three families, first reading"] = "sets that can end at once: %s; allowed for the round: 1 or 3" % [n for n, w in most[1]["ways to end this many sets at once"].items() if w]

# Q884: places left empty round a lone end, and what the lines through a closed surface add up to
empty = {}
for lanes in (1, 2, 3, 4):
    places = PORTS * lanes
    ways = fillings(places) if lanes < 4 else None
    if ways is None:                                            # 33^4 cells are too many to be handy: strands folded to what matters, the parity and the sum
        left = {places - t for t in range(places + 1) if t % 2 == 1}
        empty[lanes] = {"empty places beside a lone end, all that occur": sorted(left), "by": "the sum of the lines is odd, so an odd number of places is taken"}
        continue
    seen = {}
    for n in (1, 3):
        taken = np.zeros(places + 1)
        for m in range(-lanes, lanes + 1):
            if m % n:
                continue
            at = [places + m] * 4
            at[3] += 1
            if max(at) < ways.shape[1] and min(at) >= 0:
                taken += ways[(slice(None),) + tuple(at)]
        seen["sets of %d" % (4 * n)] = [places - t for t in range(places, -1, -1) if taken[t] > 0]
    empty[lanes] = {"empty places beside a lone end, all that occur": seen}
    assert all(e % 2 == 1 for v in seen.values() for e in v)
out["a lone end on one voxel"] = empty
outside = {}
for name, ends in (("electron", [3]), ("proton", [0, 1, 2]), ("hydrogen atom", [0, 1, 2, 3])):
    for n in (1, 3):
        sums = {(len(ends) + 4 * n * m) for m in range(-3, 4)}  # voxels in between let go of whole sets only
        outside["%s, sets of %d" % (name, 4 * n)] = {"lines counted outward, up to a multiple of %d" % (4 * n): sorted({s % (4 * n) for s in sums})}
out["read from outside"] = outside

# Q885: one at a time, by the formula of section 9DD; three at once by size, d to the power 28
HBARC, HBAR, YEAR, MP = 0.1973269804e-15, 6.582119569e-25, 3.15576e7, 0.93827208816      # GeV m, GeV s, s, GeV


def one(d, W=.11, grow=1.):
    """Years for a proton that ends with an electron's partner, full strength at the spacing d (section 9DD)."""
    from importlib import util
    spec = util.spec_from_file_location("pa_paper", os.path.join(HERE, "..", "partner", "pa_paper.py")); m = util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.proton(d, W, grow)


D, KNOWN, KNOWN3 = 5e-28, 2.4e34, 1.2e26
now = one(D)
three = {}
for scale in (.25, .5, 1.):
    rate = HBAR / (KNOWN3 * YEAR)                               # GeV
    three["strong push's scale %.2f GeV" % scale] = (rate / scale ** 29) ** (1 / 28) * HBARC
out["one at a time"] = {"life at 5e-28 m, years": now, "spacing for the known life, m": D * (now / KNOWN) ** .25, "life at the Planck length, years": now * (D / 1.616255e-35) ** 4}
out["three at once"] = {"largest spacing, m": three, "over today's ceiling": {k: v / D for k, v in three.items()}, "life at 5e-28 m, years, power of ten": {k: float(np.log10(KNOWN3) + 28 * np.log10(v / D)) for k, v in three.items()}}
json.dump(out, open(os.path.join(HERE, "counts.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
