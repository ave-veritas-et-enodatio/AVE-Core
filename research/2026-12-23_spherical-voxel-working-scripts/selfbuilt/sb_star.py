"""What sort of tie a star point at the row's end could be made of. Added after the lines were fixed, on a hint of the thread on spin: a bundle with one line's end on each of the
four strands is not noticed by light and color. In waves that is one lepton and three quarks of three colors, spins adding to nought. By counting only. Such a tie is the node of
sections 9HB and 9DQ, which had tried out what it does.
  1 which such ties of four keep color, the weak force and charge;
  2 which phases, one for each sort of wave, they leave free together;
  3 whether what is left free adds up to nought, as it must if the waves are to end without a rest: over all sixteen, and without the right neutrino."""
from fractions import Fraction as H
from itertools import combinations_with_replacement

#        strands,   weak pair, mean charge, hand, waves of this sort
SORTS = {"Q": ("quark", 2, H(1, 6), +1, 6), "L": ("lepton", 2, H(-1, 2), +1, 2), "u": ("quark", 1, H(2, 3), -1, 3), "d": ("quark", 1, H(-1, 3), -1, 3),
         "e": ("lepton", 1, H(-1), -1, 1), "n": ("lepton", 1, H(0), -1, 1)}
NAMES = list(SORTS)


def ties():
    quarks = [k for k in NAMES if SORTS[k][0] == "quark"]
    for three in combinations_with_replacement(quarks, 3):
        for lepton in ("L", "e", "n"):
            t = three + (lepton,)
            left = sum(SORTS[k][1] == 2 for k in t)                           # waves with the weak label are the left ones: they have to come in twos, for spin and label
            if left % 2 == 0 and sum(SORTS[k][2] for k in t) == 0:
                yield t


def rank(rows):
    """Of a table of fractions"""
    a, r = [[H(v) for v in row] for row in rows], 0
    for c in range(len(a[0])):
        p = next((i for i in range(r, len(a)) if a[i][c]), None)
        if p is None:
            continue
        a[r], a[p] = a[p], a[r]
        a = [row if i == r else [v - row[c] / a[r][c] * w for v, w in zip(row, a[r])] for i, row in enumerate(a)]
        r += 1
    return r


def rest(x, sorts):
    """Left less right: of the phase itself, its cube, and its square against charge and charge's square against it, then with color and with the weak force"""
    s = lambda f, keep=lambda k: True: sum(SORTS[k][3] * SORTS[k][4] * f(k) for k in sorts if keep(k))
    y = lambda k: SORTS[k][2]
    return [s(lambda k: x[k]), s(lambda k: x[k]**3), s(lambda k: x[k]**2 * y(k)), s(lambda k: x[k] * y(k)**2),
            s(lambda k: x[k] / 3, lambda k: SORTS[k][0] == "quark"), s(lambda k: x[k] / 2, lambda k: SORTS[k][1] == 2)]


def main():
    found = list(ties())
    print("ties of one lepton and three quarks that keep color, the weak force and charge:", ", ".join("".join(t) for t in found))
    table = [[t.count(k) for k in NAMES] for t in found]
    kept = lambda v: all(sum(a * b for a, b in zip(row, v)) == 0 for row in table)
    print(f"six sorts have six phases of their own; the ties leave {len(NAMES) - rank(table)} free")
    charge = [SORTS[k][2] for k in NAMES]
    count = [H(1, 3) if SORTS[k][0] == "quark" else H(-1) for k in NAMES]
    print("they are charge's (its weak share left out) and quarks less leptons:", kept(charge) and kept(count) and rank([charge, count]) == 2 == len(NAMES) - rank(table))
    for name, v in (("charge", charge), ("quarks less leptons", count)):
        x = dict(zip(NAMES, v))
        print(f"  {name}: rest over all sixteen {[str(r) for r in rest(x, NAMES)]}, without the right neutrino {[str(r) for r in rest(x, [k for k in NAMES if k != 'n'])]}")
    no = [[t.count(k) for k in NAMES if k != "n"] for t in found if "n" not in t]
    print(f"without the right neutrino: {len(no)} ties, {5 - rank(no)} phases free, the same two")


if __name__ == "__main__":
    main()
